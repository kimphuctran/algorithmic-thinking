# Revenir au manuel et poursuivre

Le parcours reprend les quinze chapitres de *Algorithmic Thinking in the Age of Generative AI – From Real-World Problems to Responsible Computational Solutions*, de Kim Phuc Tran, manuscrit soumis, version de décembre 2026. Les renvois ci-dessous suivent les numéros de chapitre du manuscrit. La lecture de chaque chapitre peut commencer par la question indiquée.

| Chapitre | Question dans le manuel | Où la retrouver dans le parcours ENSAIT |
|---|---|---|
| 1 · Pourquoi étudier les algorithmes ? | Quelle question est-on vraiment en train de résoudre ? | Ouverture et CM1, longueur continue d'un rouleau |
| 2 · Espace d'états | Que faut-il garder en mémoire après chaque événement ? | CM1, stock admis et stock en attente |
| 3 · Structures de données | Quelles opérations une représentation rend-elle possibles ? | CM1 et TD, listes, dictionnaires et références en double |
| 4 · Conception classique | Quand une solution partielle permet-elle d'écarter des choix ? | CM2 et TD, dichotomie, graphe et assortiment |
| 5 · Correction, approximation et taille | Comment justifier le résultat et compter le travail ? | CM2 et TP1, invariant, pire cas, coût de préparation |
| 6 · Parcours en profondeur et composantes | Où le prototype peut-il revenir en retouche ? | CM2 et prolongement Réseaux, suivre des flèches et vérifier le retour |
| 7 · Plus courts chemins entre tous les sites | Quel délai obtenir si un site relais est autorisé ? | Prolongement Réseaux, stock, atelier relais et montage |
| 8 · Flots, coupes et couplages | Peut-on tester tous les lots sur des bancs compatibles ? | CM2 et prolongement Réseaux, deux lots et deux bancs |
| 9 · Données et apprentissage | L'information était-elle disponible au moment de décider ? | CM3, TP2 et TP3, unités, normalisation et séparation chronologique |
| 10 · Évaluation et capacité | Combien d'alertes deviennent des contrôles effectifs ? | CM3 et TD, rappel, précision, calibration et capacité |
| 11 · Explication et contrôle humain | Quelle observation peut faire réviser une décision ? | CM3, TD et CM4, justification et vérification humaine |
| 12 · Recherche et génération | Quelles sources entrent dans la réponse, et peut-on les vérifier ? | CM4 et TD, tri des fiches, budget, réponse étayée ou en attente |
| 13 · Décisions dans plusieurs secteurs | La même règle garde-t-elle le même sens ailleurs ? | CM4 et TP3, référence exacte, tailles, transfert prévision–commande |
| 14 · Évaluer en situation | Peut-on rejouer le choix, l'arrêter et reprendre ? | CM4 et TP3, essai chronologique, journal et repli |
| 15 · Retour à la question de départ | Que faudrait-il changer dans l'énoncé initial ? | Question finale ci-dessous sur l'affectation de stock |

Le cours en 15 h met au premier plan des calculs qu'on peut refaire à la main. Le chapitre 4 prolonge le graphe par les plus courts chemins pondérés et les plans de tâches. Le chapitre 5 approfondit les garanties d'approximation et les coûts de mémoire. Les chapitres 9 et 12 prolongent le parcours vers les modèles statistiques et la recherche avec génération. L'annexe E du manuel propose le prolongement théorique sur les circuits et les limites de la vérification.

## Un dernier bon de commande

Une boutique commande trois vestes taille M pour vendredi. La vue nationale affiche quatre unités M. Deux sont à Lille et disponibles jeudi. Une est à Lyon et arriverait lundi. Une quatrième, à Lille, est réservée. Quelle quantité l'équipe peut-elle promettre ? Donnez un test qui distingue une erreur de délai d'une erreur de réservation. Indiquez ce qu'il faudrait connaître pour réviser la promesse.

**Correction.** À vendredi, deux unités satisfont simultanément les contraintes de taille, de délai et de disponibilité. La proposition est une livraison de deux, avec une unité restant à arbitrer. Pour tester le délai, avancer seulement l'arrivée de l'unité de Lyon au jeudi : la promesse passe à trois. Revenir aux données d'origine et libérer seulement la réservation lilloise : on passe aussi à trois. Partir à chaque fois du même état sépare les deux causes. L'accord du client pour une livraison partielle ou pour un report relève d'une décision distincte. Un total stocké seul ne permet pas de reconstruire cette réponse.

## Lire quelques symboles sans perdre les unités

| Écriture | Lecture | Exemple |
|---|---|---|
| `x[i]` | Valeur de la liste à la position i, en commençant à 0 | Pour `x=[18, 20]`, `x[1]` vaut 20 |
| `len(x)` | Nombre d'éléments | Deux semaines dans la liste ci-dessus |
| `//` | Division entière arrondie vers le bas | `5 // 2` vaut 2 pour le milieu d'une recherche |
| ≥ et ≤ | L'égalité est comprise | 300 cm est suffisant pour un besoin ≥ 300 cm |
| Δ | Différence entre deux valeurs | 320 − 300 = 20 cm disponibles après la coupe |
| Valeur absolue | Taille d'un écart, quel que soit son signe | 20 prévus, 24 vendus donnent 4 pièces d'écart |
| Moyenne | Somme divisée par le nombre de valeurs | Moyenne de 18 et 22 ventes : 20 pièces |
| Distance au carré | Somme des carrés des écarts sur les colonnes retenues | Sur deux axes normalisés, (0,1) et (1,1) donnent 1 |
| MAE | Moyenne des erreurs absolues | Une MAE égale à 2 signifie deux pièces d'écart en moyenne |
| RMSE | Racine de la moyenne des carrés des erreurs | Pour 0 et 4 pièces d'erreur, √8 ≈ 2,83 pièces |
| O(n) | Borne de croissance proportionnelle au nombre d'entrées | Doubler le catalogue peut doubler le nombre de lectures |
| O(log n) | Le nombre d'étapes croît comme le nombre de divisions par deux | Diviser à répétition un intervalle trié de références |

## Choisir un outil de données

Le TP se résout avec Python seul. Quand un atelier transmet plusieurs milliers de relevés, les bibliothèques peuvent reprendre les mêmes opérations. Une ligne doit toujours garder le même sens entre deux étapes. Dans cet exemple autonome, une ligne est un lot, « eau » est un nombre de litres par kg de tissu et « masse » est la masse produite en kg.

```python
import pandas as pd
import matplotlib.pyplot as plt

lots = pd.DataFrame({"lot": ["A", "B"], "eau": [40, 60],
                     "masse": [80, 20]})
litres = lots["eau"] * lots["masse"]
print(litres.sum() / lots["masse"].sum())
ax = lots.plot.bar(x="lot", y="eau", legend=False)
ax.set_ylabel("Eau (L/kg de tissu)")
plt.tight_layout()
plt.show()
```

**Calcul à vérifier.** Les deux lots ont utilisé 3 200 et 1 200 litres. Les 100 kg produits ont donc utilisé 44 L/kg. La moyenne simple, 50 L/kg, donne le même poids au petit et au grand lot ; elle répond à la question « quelle est la moyenne des deux lots ? ». Pour une comparaison de procédés, préciser le produit, le périmètre et les masses observées. Dans NumPy, un tableau représente ces nombres en colonnes ou en lignes. Dans pandas, des noms de colonnes désignent les grandeurs. Matplotlib sert à mettre ces valeurs en graphique. Dans scikit-learn, `fit` apprend avec les données fournies et `predict` applique ce qui a été appris. Conserver à part ce qui servira à évaluer.

## Quatre idées à essayer après les séances

**Un tri garde-t-il l'ordre d'arrivée ?** Trois commandes entrent dans l'ordre B, C, A avec les priorités 2, 1, 2. Un tri par priorité croissante qui est *stable* donne C, B, A. La priorité 1 passe devant. B a précédé A dans le groupe de priorité 2. Changer la clé de tri pour ajouter la référence ferait passer A avant B. Décider quelle règle l'atelier veut appliquer avant de trier.

**Une règle récursive pour un motif de tissage.** Un rapport d'armure est un petit motif que l'on répète. Pour découper mentalement un motif de huit fils en deux moitiés jusqu'aux fils isolés, dessiner les tailles 8, 4, 2, 1 sur une branche. L'appel sur une seule case s'arrête. Les appels sur des moitiés strictement plus petites garantissent qu'on atteint ce cas. Le dessin complet a huit feuilles et sept divisions ; la profondeur d'une branche seule ne compte pas tout le travail.

**Qu'est-ce que le programme vérifie ?** Une proposition d'assortiment occupe 3 + 3 = 6 m et rapporte 5 + 5 = 10 points. On vérifie facilement que cette solution respecte un budget de 6 m. Pour affirmer que 10 est le meilleur score possible, il faut en plus écarter chaque meilleure solution éventuelle. Au CM2, le tableau des sous-problèmes réalise ce travail pour la petite collection proposée.

**Une recommandation modifie ce que l'on observe.** Une boutique place la veste A en vitrine 8 jours et réalise 4 ventes ; la veste B est exposée 2 jours et se vend 2 fois. A a le total le plus élevé, B le taux par jour le plus élevé. Si B n'a été exposée que le samedi, les jours ne sont pas comparables. Avant de modifier toute la collection, alterner les emplacements sur des jours comparables et noter fréquentation, stock et ruptures.

## Reconstituer une décision

À la fin d'un TP, une autre personne doit pouvoir reprendre la feuille suivante.

| Information à conserver | Exemple de réponse attendue |
|---|---|
| Question et unité | Combien de pièces commander pour une semaine ? |
| Entrées connues au moment du choix | Ventes arrêtées à la fin de la semaine 8, stock vérifié |
| Règle et contrainte | Dernière valeur, réserve annoncée, commande en colis entiers |
| Comparaison | Rejouer la même date avec une moyenne mobile et le même stock |
| Cas qui ferait réviser | Rupture en rayon ayant limité les ventes observées |
| Action et responsable | Quantité proposée au responsable approvisionnement ; confirmation consignée |

## Référence du manuel soumis

Tran, K. P. (2026). *Algorithmic Thinking in the Age of Generative AI: From Real-World Problems to Responsible Computational Solutions*. University textbook, December 2026.

Cette référence reprend la forme donnée par l’auteur à la page de titre intérieure du manuscrit. Les exemples de la capsule Indigo sont des adaptations pédagogiques pour l’ENSAIT. Pour refaire un raisonnement, retrouvez la section numérotée, puis reprenez vos propres données de coupe ou d’expédition. Le [compagnon du manuel](https://kimphuctran.github.io/algorithmic-thinking/) donne accès aux exemples et aux carnets associés.

| Lorsque vous reprenez le dossier du TD | Passage à ouvrir | Question à vous poser sur le cas Indigo |
|---|---|---|
| Choix du rouleau | § 3.6, *What must a solution promise?* et § 3.8, *How can we check the result?* | Quelle condition prouve qu’un bon de coupe peut être exécuté ? |
| Index des longueurs | § 4.1, *When can a search skip half the work?* | Quelles longueurs puis-je écarter sans perdre la première pièce suffisante ? |
| Coût de la recherche | §§ 5.1–5.2, correction et choix de l’opération à compter | Compte-t-on les fiches consultées ou les centimètres de tissu ? |
| Prévision des ventes | § 9.2, *A wrong thermometer and a forecast from the future* | La vente que j’utilise était-elle déjà connue ? |
| File de colis à 14 h | §§ 10.1 et 10.3, score, alerte et capacité | Combien de défauts restent derrière la dernière place disponible ? |
| Transmission à l’atelier | § 11.2, *What can the person do with the explanation?*, et §§ 12.1, 12.10 | Quelle fiche ou quelle personne permet de confirmer une consigne en attente ? |
