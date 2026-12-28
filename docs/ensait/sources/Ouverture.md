# Entrer dans le cours

Vous concevez une manchette de sport en maille, destinée à une petite série. Avant de choisir le fil, les mesures et la date de livraison, trois personnes vous posent trois questions différentes. La responsable matière veut savoir si le tricot conserve la largeur prévue. La responsable du prototype instrumenté demande si une mesure absente vient d’un mauvais contact. L’équipe approvisionnement veut savoir combien de pièces elle peut promettre vendredi. Dans les trois cas, une réponse utile commence par une règle que quelqu’un d’autre peut suivre et vérifier.

Ce cours d’**algorithmique** s’adresse aux **étudiants de première année de l’ENSAIT**. On commence avec un crayon. Savoir programmer, manipuler des formules ou connaître les textiles connectés à l’avance ne fait pas partie des prérequis. Un « lot » est une quantité de matière suivie sous une référence. La « laize » est la largeur d’une étoffe. Les nombres et les seuils employés dans les exercices sont des données de travail fictives.

Une même habitude traverse les huit séances. Formulez la décision en une phrase, choisissez une entrée et son unité, anticipez le résultat à la main, puis cherchez un cas qui pourrait faire échouer votre règle. Écrivez ensuite un pseudo-code lisible par vos camarades. Python est la langue choisie ici pour exécuter et tester les instructions. C’est la méthode de conception que vous pourrez emporter dans un autre langage ou dans un autre atelier.

Les **cours magistraux (CM)** servent à découvrir et à tracer une méthode. Le **travail dirigé (TD)** est une séance guidée sur papier. Les **travaux pratiques (TP)** se déroulent sur ordinateur. Quatre CM d’une heure donnent 4 h, le TD dure 2 h d’affilée et les trois TP de trois heures donnent 9 h. Au total, 4 + 2 + 9 = 15 heures. Dans « TP2 », le chiffre indique le deuxième TP.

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
| Mettre au point un textile connecté | Décidez quoi inscrire quand le capteur d’une manchette ne renvoie aucune valeur. | Premiers pas pour la logique, CM3 pour évaluer une alerte, réseaux pour affecter les bancs d’essai. |
| Piloter une chaîne d’approvisionnement | Décidez combien promettre quand le stock est réparti entre plusieurs rouleaux ou sites. | CM1 pour l’état des stocks, TD de la capsule Indigo pour la file de contrôle, TP3 pour une commande de collection. |

## Huit séances, quinze heures

| Séance | Durée | Question à résoudre | Trace à conserver |
|---|---:|---|---|
| CM1 | 1 h | Quels mètres du rouleau peut-on promettre ? | État du stock après chaque mouvement |
| CM2 | 1 h | Comment choisir une laize ou un assortiment sans tout essayer ? | Intervalle de recherche et contre-exemple |
| TD | 2 h consécutives | Comment faire passer la capsule Indigo du bon de coupe au départ des colis ? | Bon de coupe, file à 14 h, bilan d’audit et décision sur l’étiquette |
| TP1 | 3 h | Combien de références doit-on lire pour retrouver un article ? | Deux recherches, résultats et mesures |
| CM3 | 1 h | Que peut-on apprendre d'un tableau de mesures ou de ventes ? | Groupes, erreurs et capacité de contrôle |
| TP2 | 3 h | Quels procédés textiles se ressemblent sur deux indicateurs ? | Données mises à l'échelle et groupes expliqués |
| CM4 | 1 h | Que peut-on publier sur une étiquette ? | Fiche en vigueur, règle de décision et repli |
| TP3 | 3 h | Combien de T-shirts commander la semaine prochaine ? | Essai sur le passé et commande en colis entiers |

**Évaluation.** Le TD est une séance d’entraînement de deux heures. Il a lieu après le CM2. Les données utiles à l’audit sont introduites dans le TD, puis reprises au CM3. Chaque TP est individuel et noté sur 20. La note finale est la moyenne des trois notes de TP. Il n'y a pas de devoir surveillé. Les projets et lectures signalés en fin de polycopié servent à prolonger le cours à son rythme.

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

**Première lecture de Python.** Un nombre comme `7` peut être additionné. Un texte comme `"R07"` garde son zéro initial. Le signe `=` donne une valeur à un nom. Le signe `==` pose une question dont la réponse est vraie ou fausse. Le premier élément d'une liste porte le numéro 0. Les quatre espaces en début de ligne montrent quelles instructions dépendent d'une boucle ou d'une condition.

```python
longueurs = [150, 320, 290]
total = 0
for longueur in longueurs:
    if longueur >= 300:
        total = total + 1
print(total)
```

Cachez la dernière ligne. Après 150, le compteur reste à 0. Après 320, il passe à 1. Après 290, il reste à 1. Le programme affiche donc **1 pièce assez longue**. Si vous attendiez 760 cm, vous avez calculé la somme des longueurs : c'est une autre question. Refaites le calcul avec une liste vide, puis avec une pièce de 300 cm.

Pour comparer vos traces en classe, commencez avec les mêmes jeux d’essai. Vous pouvez ensuite transposer un exemple à une matière, à un prototype ou à un atelier que vous connaissez, en choisissant des valeurs fictives.

Pour un projet de textile de santé, passez du CM3 au dossier **Du fil sensible à une décision vérifiable**. Vous y trouverez un fil de mesure du glucose sudoral, une électrode tricotée et un audit d’inspection de mailles issu de la démarche TEX-KNOW. Les ateliers se manipulent dans le navigateur, y compris dans le dossier hors ligne.
