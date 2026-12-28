# Entrer dans le cours

Vous concevez une manchette de sport en maille, destinée à une petite série. Avant de choisir le fil, les mesures et la date de livraison, trois personnes vous posent trois questions différentes. La responsable matière veut savoir si le tricot conserve la largeur prévue. La responsable du prototype instrumenté demande si une mesure absente vient d’un mauvais contact. L’équipe approvisionnement veut savoir combien de pièces elle peut promettre vendredi. Dans les trois cas, une réponse utile commence par une règle que quelqu’un d’autre peut suivre et vérifier.

Ce cours d’**algorithmique** s’adresse aux **étudiants de première année de l’ENSAIT**. On commence avec un crayon. Savoir programmer, manipuler des formules ou connaître les textiles connectés à l’avance ne fait pas partie des prérequis. Un « lot » est une quantité de matière suivie sous une référence. La « laize » est la largeur d’une étoffe. Les nombres et les seuils employés dans les exercices sont des données de travail fictives.

Une même habitude traverse les différentes activités. Formulez la décision en une phrase, choisissez une entrée et son unité, anticipez le résultat à la main, puis cherchez un cas qui pourrait faire échouer votre règle. Écrivez ensuite un pseudo-code lisible par vos camarades. Python est la langue choisie ici pour exécuter et tester les instructions. C’est la méthode de conception que vous pourrez emporter dans un autre langage ou dans un autre atelier.

Le **cours magistral (CM)** dure 4 heures et dispose d’un seul diaporama. Le **travail dirigé (TD)** est une séance guidée sur papier de 2 heures. Les **travaux pratiques (TP)** se déroulent sur ordinateur. Chacun des trois TP dure 3 heures. L’ensemble représente 4 + 2 + 9 = 15 heures. Dans « TP2 », le chiffre indique le deuxième TP.

Pour retrouver la démarche dans le livre de Kim Phuc Tran, lisez d’abord les sections 3.6 et 4.1. La première demande de dire ce que la procédure doit garantir. La seconde montre à quelle condition on peut écarter la moitié d’une recherche. Dans le TD, ces deux idées servent successivement à choisir un rouleau bien identifié puis à chercher une longueur dans un index trié. La référence bibliographique complète figure en fin de polycopié.

## Lire une règle d’atelier sur le papier et à l’écran

| Sur la feuille | À lire ainsi | Dans la commande de coupe |
|---|---|---|
| 3,00 m = 300 cm | m signifie mètre, cm centimètre. Chaque mètre contient 100 cm. | 3,00 est un seul nombre. En Python, la même valeur décimale s’écrit `3.00`. |
| Longueur ≥ 300 cm | Longueur supérieure **ou égale** à 300 cm. | Une pièce de 300 cm passe le test. En Python, on écrit `longueur >= 300`. |
| Meilleur ← R03 | Retenir désormais la référence R03. La flèche va de la valeur vers la mémoire nommée « meilleur ». | Dans `meilleur = "R03"`, les guillemets entourent un texte. `meilleur == "R03"` vérifie ensuite qu’on a gardé ce texte. |
| 1/4 = 25 % | Une pièce sur quatre, soit vingt-cinq sur cent. | Si un seul des quatre défauts confirmés a été contrôlé à temps, la proportion vaut 25 %. |

Dans les tableaux à remplir, « … » vous invite à prévoir une réponse. Dans une fiche de mesure, « absente » signale au contraire que la mesure manque. Pour déchiffrer un signe pendant un exercice, consultez le glossaire dans les repères de fin de cours ou la [fiche des symboles](https://kimphuctran.github.io/algorithmic-thinking/ensait/supports/Fiche_des_symboles.pdf).

## Trois façons de lire ce polycopié

| Si vous aimez… | Commencez par ce geste | Retrouvez-le ensuite |
|---|---|---|
| Concevoir une matière textile | Comparez deux bandes de maille à largeur égale, mais dont une fiche reste en attente. | Premiers pas, TD de la capsule Indigo pour les contraintes de coupe, TP2 pour comparer deux procédés. |
| Mettre au point un textile connecté | Décidez quoi inscrire quand le capteur d’une manchette ne renvoie aucune valeur. | Premiers pas pour la logique, le cas « Données » pour évaluer une alerte, réseaux pour affecter les bancs d’essai. |
| Piloter une chaîne d’approvisionnement | Décidez combien promettre quand le stock est réparti entre plusieurs rouleaux ou sites. | Le cas « Stock » pour l’état des stocks, TD de la capsule Indigo pour la file de contrôle, TP3 pour une commande de collection. |

## Comment répartir les quinze heures ?

Le même support de CM convient à plusieurs organisations. Vous pouvez parcourir les quatre heures de CM, faire le TD, puis les trois TP. Vous pouvez aussi travailler deux heures de CM, passer au TD de deux heures, reprendre les deux heures de CM restantes, puis aborder les trois TP. Le TD fournit ses données, ses définitions et sa feuille de trace. Le repère de reprise dans le diaporama permet à l’enseignant d’adapter le déroulement.

| Dans le CM continu | Temps indicatif | Ce que vous produisez |
|---|---:|---|
| Besoin, algorithme, contrat et pensée algorithmique | 35 min | Une règle d’acceptation, un contre-exemple et une trace papier |
| Règles explicites, apprentissage et histoire de l’IA | 25 min | Un choix argumenté entre calcul exact, estimation et contrôle humain |
| De la règle au programme Python | 60 min | Une fonction, un parcours, une trace et des tests de frontière |
| Familles d’algorithmes et complexité | 45 min | Un choix de méthode, ses conditions et une opération à compter |
| Concevoir une règle et un apprentissage | 40 min | Deux décisions vérifiées sur les mêmes lots de jersey |
| Concevoir avec une IA et vérifier son apport | 35 min | Une vérification indépendante, un bilan de coût et une règle de recours |

| Autres activités | Durée | Question traitée |
|---|---:|---|
| TD · Capsule Indigo | 2 h | Comment choisir un rouleau, préparer la file et vérifier l’étiquette avant le départ ? |
| TP1 · Catalogue | 3 h | Combien de références doit-on lire pour retrouver un article ? |
| TP2 · Procédés textiles | 3 h | Quels procédés se ressemblent sur deux indicateurs ? |
| TP3 · Commande de collection | 3 h | Combien de tee-shirts commander la semaine prochaine ? |

Le diaporama du CM comprend un parcours de quatre heures et une réserve d’exemples. Dans le polycopié, les études sur le stock, la laize, les données et l’étiquette permettent d’approfondir un cas au choix. Le [simulateur du jersey](https://kimphuctran.github.io/algorithmic-thinking/ensait/labo/atelier-conception.html) reprend exactement les lots de l’exemple enseigné.

**Évaluation.** Le TD est une séance d’entraînement de deux heures. Les données utiles à l’audit figurent dans son énoncé. Chaque TP est individuel et noté sur 20. La note finale est la moyenne des trois notes de TP. Il n'y a pas de devoir surveillé. Les projets et lectures signalés en fin de polycopié servent à prolonger le cours à son rythme.

| Sur chacun des trois TP | Points sur 20 | Exemple de preuve attendue |
|---|---:|---|
| Exactitude et tests | 5 | Une prédiction juste et un test qui détecte une erreur précise |
| Reproductibilité | 4 | Même entrée, même règle, résultat retrouvé en repartant du début |
| Analyse et complexité | 4 | Nombre de lectures, de distances ou de semaines utilisées, avec l'unité |
| Interprétation et limites | 4 | Décision proposée et situation où il faut la revoir |
| Code et communication | 2 | Noms lisibles, unités sur les axes, retour expliqué |
| Usage responsable de l'aide éventuelle | 1 | Première tentative, vérification personnelle et indication de l'aide reçue, le cas échéant |

## Commencer avec ou sans Python

Pour une première manipulation, ouvrir l'atelier dans un navigateur. Choisir le TP, noter un résultat attendu, modifier une seule entrée et regarder quelle étape change. Pour écrire soi-même le programme, ouvrir le carnet **étudiant** correspondant dans Jupyter ou dans Colab. Les trois carnets **corrigés** permettent de reprendre une étape après l'essai. Les scripts fonctionnent aussi en Python 3.10 ou plus récent. Les mesures de temps de deux machines peuvent différer.

Le portail du module rassemble les supports de séance, la projection et les ateliers. Dans le dossier téléchargé, ouvrir `index.html`. Pour retrouver le cours en ligne : [kimphuctran.github.io/algorithmic-thinking/ensait/](https://kimphuctran.github.io/algorithmic-thinking/ensait/).

Pour approfondir les textiles portés, le dossier **Du fil sensible à une décision vérifiable** réunit le fil de mesure du glucose sudoral sur banc, l’électrode tricotée et un audit d’inspection issu de TEX-KNOW. Ces exemples sont disponibles dans le navigateur, y compris hors ligne.
