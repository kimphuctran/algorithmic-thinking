# TP2 · Comparer des procédés de textiles synthétiques

**Travail individuel · 180 min.** Une équipe de collection veut choisir des lots à examiner pour son prochain audit. Six fiches pédagogiques donnent l’eau utilisée par kilogramme produit et la quantité de polyester vierge pour 100 kg de produit. Vous allez former deux groupes de procédés semblables et dire ce qu’une visite d’atelier devrait encore vérifier. Matériel : `data/procedes.csv`, le carnet étudiant TP2 et l’onglet « Procédés » du laboratoire.

## Lire les unités · 25 min

| Lot | Produit | Eau (L/kg) | Polyester vierge (kg/100 kg) |
|---|---|---|---|
| A | Doublure satin | 42 | 12 |
| B | Tulle souple | 44 | 16 |
| C | Polaire fine | 48 | 14 |
| D | Taffetas | 68 | 36 |
| E | Maille sport | 72 | 40 |
| F | Sergé | 76 | 38 |

Ces données sont fictives. Pour chaque lot, imaginez une ligne de production et un produit fini sortant de cette ligne. Que représentent 42 et 12 pour le lot A ? Peut-on retrouver l’eau totale du lot sans connaître sa masse ? Pourquoi un classement par litres totaux pourrait-il favoriser mécaniquement les petits lots ?

## Ramener chaque colonne entre 0 et 1 · 35 min

Pour une valeur, soustrayez le minimum de sa colonne, puis divisez par la différence entre le maximum et le minimum. Lorsque toutes les valeurs sont identiques, placez cette colonne à zéro. Calculez les deux coordonnées de A, B et F. Codez cette transformation dans le carnet. Vérifiez que chaque colonne variable contient bien un zéro et un un. Prédisez ce qui changerait si on remplaçait les litres par des millilitres avant cette transformation.

## Former deux groupes · 55 min

Un centre est le point moyen d’un groupe. Au premier tour, prenez pour centres les lots A et F. Pour chaque lot, calculez le carré de la distance à chaque centre : additionnez le carré de l’écart d’eau normalisée et le carré de l’écart de polyester normalisé. Donnez le lot au centre le plus proche. En cas d’égalité, choisissez le groupe 1. Recalculez chaque centre en faisant la moyenne des points qui lui ont été attribués. Si un groupe est vide, conservez son centre précédent. Recommencez jusqu’à obtenir deux affectations successives identiques.

1. Calculez les deux distances au carré pour B, puis attribuez-lui un numéro de groupe.
2. Faites l’affectation des six lots. Déterminez les deux nouveaux centres sur papier, puis contrôlez dans l’interface.
3. Programmez le calcul de distance et l’affectation. Tracez la dispersion, définie comme la somme des distances au carré entre chaque lot et le centre recalculé de son groupe. Conservez les valeurs complètes durant le calcul.

## Changer l’initialisation · 35 min

Recommencez avec les lots A et B comme centres de départ. Dans l’interface, parcourez les tours un par un. Relevez les groupes et la dispersion au premier tour, puis au dernier. Comparez au résultat obtenu avec A et F. Expliquez pourquoi permuter les numéros 1 et 2 ne change pas les groupes de lots. Combien de distances calcule une affectation si l’on étudie 600 lots avec deux centres ?

## Rendre une note d’atelier · 30 min

Remettez le carnet, le tableau des deux groupes dans les unités métier et une note de cinq lignes. Choisissez un lot de chaque groupe pour préparer un audit, expliquez votre choix et demandez deux mesures supplémentaires. Signalez une limite du jeu d’essai. Distinguez la description d’un groupe et le jugement sur la durabilité d’un produit.

## Corrigé · Unités et mise à l’échelle

Le procédé A utilise 42 L par kilogramme produit et incorpore 12 kg de polyester vierge par 100 kg. Pour 250 kg produits aux mêmes conditions, cela donnerait 10 500 L et 30 kg. L’intensité d’eau et la taille du lot répondent à deux questions différentes. Le minimum et le maximum valent 42 et 76 pour l’eau, 12 et 40 pour le polyester. Ainsi B devient ((44 − 42)/34, (16 − 12)/28), soit (0,05882 ; 0,14286). A devient (0 ; 0) et F (1 ; 0,92857). Le maximum en polyester est atteint par E. En millilitres, numérateur et dénominateur de la coordonnée d’eau sont multipliés par 1 000, donc son résultat reste identique.

```python
def normaliser_colonne(colonne):
    bas, haut = min(colonne), max(colonne)
    if haut == bas:
        return [0.0] * len(colonne)
    return [(v - bas) / (haut - bas) for v in colonne]

assert normaliser_colonne([4, 4]) == [0.0, 0.0]
```

## Corrigé · Distance, centres et dispersion

Pour B, la distance au carré à A vaut environ 0,02387. Celle à F vaut environ 1,503 ; B rejoint A. Le premier groupe contient A, B et C. En unités d’origine, son centre est ((42 + 44 + 48)/3, (12 + 16 + 14)/3), soit (44,67 L/kg ; 14 kg/100 kg). Pour D, E et F, on obtient (72 L/kg ; 38 kg/100 kg). La moyenne normalisée du premier groupe vaut (0,07843 ; 0,07143) ; celle du second vaut (0,88235 ; 0,92857). Au deuxième tour, aucun lot ne change de groupe. La dispersion finale vaut 0,06424 sur les coordonnées normalisées.

```python
def distance_carree(point, centre):
    x, y = point
    u, v = centre
    return (x - u) ** 2 + (y - v) ** 2

def affecter(point, centre_1, centre_2):
    if distance_carree(point, centre_1) <= distance_carree(point, centre_2):
        return 1
    return 2
```

Le calcul n’a pas besoin de racine carrée car le plus petit carré correspond aussi à la plus petite distance. À chaque tour, le script recalcule les moyennes des membres, puis additionne les écarts au carré au nouveau centre.

## Corrigé · Deux départs et décision

| Centres de départ | Tour | Groupe 1 | Groupe 2 | Dispersion |
|---|---|---|---|---|
| A et F | 1 | ABC | DEF | 0,06424 |
| A et F | 2 | ABC | DEF | 0,06424 |
| A et B | 1 | A | BCDEF | 1,55878 |
| A et B | 2 | ABC | DEF | 0,06424 |
| A et B | 3 | ABC | DEF | 0,06424 |

Avec A et B, presque tous les lots sont d’abord plus proches de B que de A. La moyenne du second groupe se déplace vers les lots à forte intensité d’eau. Au deuxième tour B et C passent dans le premier groupe. Le troisième confirme la stabilité. Avec 600 lots et deux centres, une affectation demande 1 200 calculs de distance.

Une note possible propose B et E, proches du centre de leur groupe. L’atelier peut comparer les types de finition et mesurer l’énergie par kilogramme et la durée d’usage du produit. Les différences observées dépendent des produits, des sites et des périodes mesurées. Six fiches et deux grandeurs permettent d’organiser une visite ; elles sont insuffisantes pour une analyse de cycle de vie ou une certification.
