# TP3 · Des ventes à la commande de T-shirts

**Travail individuel · 180 min.** Une boutique prépare la commande d’un T-shirt en taille M pour la semaine 9. Vous disposez de huit semaines de ventes, d’un stock de 10 pièces, d’une réserve souhaitée de 2 pièces et de colis indivisibles de 6. Le fournisseur livre avant la prochaine semaine. Matériel : `data/ventes.csv`, le carnet étudiant TP3 et l’onglet « Commande » du laboratoire.

## Préparer une comparaison honnête · 30 min

| Semaine | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Pièces vendues | 18 | 20 | 22 | 24 | 23 | 25 | 27 | 26 |

Méthode 1 : reprendre la dernière vente connue. Méthode 2 : prendre la moyenne des trois dernières ventes connues. Cachez la colonne 5 et toutes celles qui la suivent. Quelles observations a-t-on le droit d’utiliser pour prévoir la semaine 5 ? Calculez les deux prévisions. Expliquez pourquoi utiliser la vente de la semaine 5 pour prévoir cette même semaine rend le test trompeur.

## Avancer d’une semaine à la fois · 50 min

Écrivez une boucle qui commence à la cinquième observation et finit à la huitième. À chaque étape, transmettez uniquement les observations antérieures aux fonctions de prévision. Affichez la semaine, la vente observée et les deux estimations. Calculez pour chaque estimation l’écart absolu, la distance positive entre prévision et vente. Pourquoi utiliser sa valeur absolue ? Faites la moyenne de ces écarts pour chaque méthode sur les quatre mêmes semaines. Retenez la méthode de plus petite erreur moyenne. À égalité, prenez la dernière vente connue.

## Transformer la prévision en commande · 40 min

Avec la méthode retenue et les huit semaines d’historique, prévoyez la semaine 9. Pour obtenir le besoin, additionnez la prévision et la réserve, soustrayez le stock disponible et remplacez un résultat négatif par zéro. Calculez le plus petit nombre entier de colis suffisant. Distinguez la prévision (pièces), le besoin net (pièces), le nombre de colis et la commande (pièces). Vérifiez manuellement avec un stock de 9, puis de 40 pièces.

## Explorer deux décisions · 35 min

Dans le laboratoire, comparez des fenêtres de 2, 3 et 4 semaines pour la moyenne. Gardez les semaines 5 à 8 comme période de comparaison. Pour chaque taille de fenêtre, relevez l’erreur des deux méthodes, la prévision retenue et la commande si le stock est 10. Expliquez le saut de commande si la prévision passe de 26 à 26,5 pièces. On vous annonce une promotion en semaine 9. Quelle information complémentaire demanderiez-vous avant de transmettre le bon de commande ?

## Restituer · 25 min

Remettez le carnet exécuté, le tableau des quatre semaines et un bon de commande de trois lignes. Ajoutez votre hypothèse sur le délai de livraison. Précisez l’effet possible d’une rupture de stock passée sur les données. Nommez une vérification concrète à faire la semaine suivante.

## Corrigé · Validation dans le temps

Pour la semaine 5, les ventes disponibles sont 18, 20, 22 et 24. La dernière vente vaut 24. La moyenne sur trois semaines vaut (20 + 22 + 24)/3 = 22. Après observation de 23 ventes, les deux erreurs absolues valent 1. On avance alors d’une ligne. La tranche Python `ventes[:i]` exclut la position `i` que l’on cherche à prévoir.

| Semaine | Vente | Dernière vente | Erreur | Moyenne sur 3 | Erreur |
|---|---|---|---|---|---|
| 5 | 23 | 24 | 1 | 22 | 1 |
| 6 | 25 | 23 | 2 | 23 | 2 |
| 7 | 27 | 25 | 2 | 24 | 3 |
| 8 | 26 | 27 | 1 | 25 | 1 |

La moyenne des erreurs de la première méthode vaut (1 + 2 + 2 + 1)/4 = 1,50 pièce. La seconde obtient (1 + 2 + 3 + 1)/4 = 1,75 pièce. Une erreur de −2 et une erreur de +2 ont la même ampleur. Les additionner avec leur signe les annulerait.

```python
from statistics import mean

for i in range(4, len(ventes)):
    passe = ventes[:i]
    derniere = passe[-1]
    moyenne = mean(passe[-3:])
    print(i + 1, ventes[i], derniere, moyenne)
```

## Corrigé · Bon de commande

La dernière vente connue donne 26 pièces pour la semaine 9. Avec 10 en stock et une réserve de 2, le besoin vaut 26 + 2 − 10 = 18. Trois colis de 6 suffisent, soit 18 pièces commandées. Si le stock est 9, le besoin vaut 19 ; trois colis n’apportent que 18 pièces, donc quatre colis sont nécessaires. Avec 40 en stock, le besoin est ramené à zéro.

```python
from math import ceil

besoin = max(0, prevision + reserve - stock)
colis = ceil(besoin / 6)
pieces_commandees = 6 * colis
```

## Corrigé · Sensibilité et limites

| Fenêtre | Erreur dernière vente | Erreur moyenne mobile | Prévision retenue | Besoin net | Commande |
|---|---|---|---|---|---|
| 2 | 1,500 | 1,125 | 26,5 | 18,5 | 24 pièces |
| 3 | 1,500 | 1,750 | 26 | 18 | 18 pièces |
| 4 | 1,500 | 2,375 | 26 | 18 | 18 pièces |

À deux semaines, la moyenne de 27 et 26 donne 26,5. La fraction représente une estimation, que l’on conserve jusqu’au calcul des colis. Le besoin de 18,5 dépasse trois colis d’une demi-pièce, d’où la commande de quatre colis. Cette sensibilité est importante lorsque l’on choisit les paramètres à partir d’une courte série. Les quatre semaines ont servi à comparer les méthodes. Une nouvelle semaine mise de côté sert à vérifier le choix en situation réelle.

Bon de commande proposé avec la fenêtre prévue de trois semaines : « T-shirt, taille M, semaine 9. Commander 3 colis de 6, soit 18 pièces. Livraison avant l’ouverture de la semaine 9. » Avant une promotion, demander le calendrier, le prix prévu et des ventes d’événements comparables. Demander aussi si la taille M était disponible pendant les heures d’ouverture. Les ventes pendant une rupture sous-estiment la demande que l’on aurait pu servir.
