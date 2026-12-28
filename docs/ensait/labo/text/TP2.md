# TP2 · Comparer des procédés de textiles synthétiques

Ce travail pratique (TP2, séance 2 des TP) est individuel. Il dure 180 minutes, soit 3 heures. Une équipe de collection veut choisir des lots à examiner pour son prochain audit. Six fiches pédagogiques donnent l’eau utilisée par kilogramme produit et la quantité de polyester vierge pour 100 kg de produit. Vous allez former deux groupes de procédés semblables et dire ce qu’une visite d’atelier devrait encore vérifier. Matériel dans le dossier du laboratoire : `data/procedes.csv`, le carnet étudiant TP2 et l’onglet « Procédés » du laboratoire.

Le fichier `data/procedes.csv` est un tableau CSV (*comma-separated values*) : une ligne par observation, avec un séparateur entre les colonnes. Le carnet Python contient des cellules que l’on peut exécuter une à une.

## Se faire une image du problème

On vous remet six fiches d'échantillons, sans étiquette de famille. Un premier tri à l'œil est possible, mais un collègue doit pouvoir le refaire sans vous. Les six mesures sont déjà construites ; aucune manipulation de laboratoire n'est demandée. Notez deux idées de classement qui pourraient conduire à des groupes différents. Puis décrivez la règle commune que l'on va tester : rapprocher des lots dont **les deux mesures** se ressemblent.

Un petit exemple aide à lire un rapport. Deux échantillons de 2 kg et 5 kg consomment chacun 10 litres par kilogramme. Le premier représente 2 × 10 = 20 L et le second 5 × 10 = 50 L. Les volumes diffèrent bien que l'intensité soit identique. Un ratio permet ici de comparer des produits de masses différentes, à condition que l'on mesure l'eau sur le même périmètre.

## Lire les unités · 25 min

A à F sont les noms des six lots. Dans L/kg, la barre signifie « par ». L est le litre et kg le kilogramme. « kg/100 kg » exprime la masse de polyester vierge rapportée à 100 kg de produit. Dans les tableaux du corrigé, ABC est un raccourci pour « les trois lots A, B et C dans le même groupe ».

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

Notez un point (x ; y), où x est la position de la mesure d’eau entre ses bornes et y celle de la mesure de polyester. Le point-virgule sépare les coordonnées. Prenez un centre quelconque et formez, axe par axe, les différences entre le lot et le centre. La distance au carré est la somme des deux différences au carré. Avec des écarts de 0,2 et 0,1, elle vaut 0,2² + 0,1² = 0,05. Le symbole ² signifie « multiplié par lui-même » ; en Python, `0.2 ** 2` vaut le carré de 0,2.

Un centre est le point moyen d’un groupe. Au premier tour, prenez pour centres les lots A et F. Pour chaque lot, calculez le carré de la distance à chaque centre : additionnez le carré de l’écart d’eau normalisée et le carré de l’écart de polyester normalisé. Donnez le lot au centre le plus proche. En cas d’égalité, choisissez le groupe 1. Recalculez chaque centre en faisant la moyenne des points qui lui ont été attribués. Si un groupe est vide, conservez son centre précédent. Recommencez jusqu’à obtenir deux affectations successives identiques.

1. Calculez les deux distances au carré pour B, puis attribuez-lui un numéro de groupe.
2. Faites l’affectation des six lots. Déterminez les deux nouveaux centres sur papier, puis contrôlez dans l’interface.
3. Programmez le calcul de distance et l’affectation. Tracez la dispersion, définie comme la somme des distances au carré entre chaque lot et le centre recalculé de son groupe. Conservez les valeurs complètes durant le calcul.

## Changer l’initialisation · 35 min

Recommencez avec les lots A et B comme centres de départ. Dans l’interface, parcourez les tours un par un. Relevez les groupes et la dispersion au premier tour, puis au dernier. Comparez au résultat obtenu avec A et F. Expliquez pourquoi permuter les numéros 1 et 2 ne change pas les groupes de lots. Combien de distances calcule une affectation si l’on étudie 600 lots avec deux centres ?

## Rendre une note d’atelier · 30 min

Remettez le carnet, le tableau des deux groupes dans les unités métier et une note de cinq lignes. Choisissez un lot de chaque groupe pour préparer un audit, expliquez votre choix et demandez deux mesures supplémentaires. Signalez une limite du jeu d’essai. Distinguez la description d’un groupe et le jugement sur la durabilité d’un produit.

### La règle de calcul en français, puis en pseudo-code

Un nombre mesuré sur l'axe de l'eau et un nombre mesuré sur l'axe du polyester n'ont pas la même unité. Chaque colonne est d'abord exprimée par sa position entre le minimum et le maximum observés. Zéro dénote le minimum de la colonne étudiée ; un dénote son maximum. La valeur 0,5 désigne à mi-chemin de ces deux extrêmes. Elle ne signifie pas « 50 % d'eau » ni « 50 % de polyester » dans la matière.

```text
POUR chaque colonne, relever le minimum et le maximum
POUR chaque lot, convertir les deux nombres dans les nouvelles échelles
CHOISIR les deux premiers centres
RÉPÉTER
    POUR chaque lot, comparer ses deux distances et retenir son groupe
    POUR chaque groupe, calculer le centre de ses membres
    NOTER les membres et leur dispersion après déplacement des centres
    SI les affectations sont identiques à celles du tour précédent, terminer
    REMPLACER les centres par les centres calculés
```

Pour suivre ce texte avec des cartes, placez en abscisse la consommation d'eau et en ordonnée la quantité de polyester vierge, après mise à l'échelle. À chaque tour, comptez six attributions, une par lot. Les deux dernières lignes de la grille vous permettent de distinguer le centre qui a servi à la décision de celui qui servira au tour suivant.

| Étape du tour | Ce que vous inscrivez pour le lot B |
|---|---|
| Avant | Les deux centres actuellement utilisés |
| Lecture de la fiche | Les deux mesures de B mises à l'échelle |
| Comparaison | Deux carrés de distance et le groupe choisi |
| Après l'affectation de tous les lots | Les deux centres recalculés |

Pour comparer avec le laboratoire, sélectionnez les mêmes deux lots de départ que sur votre feuille. Cliquez sur « Former les groupes », puis parcourez les tours avec les flèches. Décrivez le premier changement que vous pouvez expliquer avec les six fiches. Un nuage de points est obtenu en plaçant chaque lot à la position déterminée par ses deux coordonnées. Deux lots proches sur ce dessin peuvent être éloignés sur une grandeur que le tableau ne contient pas.

## Défi de parcours · Design de matériaux · classer quatre mailles candidates

En prolongement, après le travail commun.

Pour préparer un atelier de conception, on relève le grammage et l'allongement de quatre mailles. Un allongement de 20 % signifie qu'une longueur de référence de 10 cm atteint 12 cm dans les conditions d'essai considérées. Ces valeurs fictives ne définissent aucune norme d'usage.

| Maille | Grammage (g/m²) | Allongement |
|---|---:|---:|
| K1 | 160 | 20 % |
| K2 | 170 | 25 % |
| K3 | 220 | 55 % |
| K4 | 230 | 60 % |

Reprenez les étapes du TP avec K1 et K4 au départ. Quel est le groupe de K2 au premier tour ? Présentez les centres finaux dans les unités du designer. Une commande demande une manche souple avec maintien après usage : quelle propriété textile faudrait-il aussi mesurer ?

### Pour relire le manuel

Dans K. P. Tran (2026), §§ 9.1 et 9.3, une ligne doit garder le même sens lorsqu’une autre équipe refait le calcul. Pour les lots A à F, conservez donc le nom de la colonne, son unité et les bornes retenues avant de comparer deux groupes.

## Corrigé détaillé

### Unités et mise à l’échelle

Le procédé A utilise 42 L par kilogramme produit et incorpore 12 kg de polyester vierge par 100 kg. Pour 250 kg produits aux mêmes conditions, cela donnerait 10 500 L et 30 kg. L’intensité d’eau et la taille du lot répondent à deux questions différentes. Le minimum et le maximum valent 42 et 76 pour l’eau, 12 et 40 pour le polyester. Ainsi B devient ((44 − 42)/34, (16 − 12)/28), soit (0,05882 ; 0,14286). A devient (0 ; 0) et F (1 ; 0,92857). Le maximum en polyester est atteint par E. En millilitres, numérateur et dénominateur de la coordonnée d’eau sont multipliés par 1 000, donc son résultat reste identique.

```python
def normaliser_colonne(colonne):
    bas, haut = min(colonne), max(colonne)
    if haut == bas:
        return [0.0] * len(colonne)
    return [(v - bas) / (haut - bas) for v in colonne]

assert normaliser_colonne([4, 4]) == [0.0, 0.0]
```

### Distance, centres et dispersion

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

### Deux départs et décision

| Centres de départ | Tour | Groupe 1 | Groupe 2 | Dispersion |
|---|---|---|---|---|
| A et F | 1 | ABC | DEF | 0,06424 |
| A et F | 2 | ABC | DEF | 0,06424 |
| A et B | 1 | A | BCDEF | 1,55878 |
| A et B | 2 | ABC | DEF | 0,06424 |
| A et B | 3 | ABC | DEF | 0,06424 |

Avec A et B, presque tous les lots sont d’abord plus proches de B que de A. La moyenne du second groupe se déplace vers les lots à forte intensité d’eau. Au deuxième tour B et C passent dans le premier groupe. Le troisième confirme la stabilité. Avec 600 lots et deux centres, une affectation demande 1 200 calculs de distance.

Une note possible propose B et E, proches du centre de leur groupe. L’atelier peut comparer les types de finition et mesurer l’énergie par kilogramme et la durée d’usage du produit. Les différences observées dépendent des produits, des sites et des périodes mesurées. Six fiches et deux grandeurs permettent d’organiser une visite ; elles sont insuffisantes pour une analyse de cycle de vie ou une certification.

### Refaire le tableau avec une calculatrice

L'étendue d'eau vaut 76 − 42 = 34 L/kg. Celle du polyester vaut 40 − 12 = 28 kg/100 kg. Pour C, on obtient (48 − 42)/34 = 6/34 pour l'eau et (14 − 12)/28 = 2/28 pour le polyester. Ces divisions suppriment les unités de chacune des deux coordonnées. Garder les fractions pendant les calculs évite que deux valeurs presque égales changent d'ordre à cause d'un arrondi.

| Lot | Eau normalisée | Polyester normalisé | Groupe au départ A/F |
|---|---:|---:|---|
| A | 0/34 = 0 | 0/28 = 0 | 1 |
| B | 2/34 ≈ 0,05882 | 4/28 ≈ 0,14286 | 1 |
| C | 6/34 ≈ 0,17647 | 2/28 ≈ 0,07143 | 1 |
| D | 26/34 ≈ 0,76471 | 24/28 ≈ 0,85714 | 2 |
| E | 30/34 ≈ 0,88235 | 28/28 = 1 | 2 |
| F | 34/34 = 1 | 26/28 ≈ 0,92857 | 2 |

B se trouve à environ 0,059 unité de A dans la direction de l'eau et à 0,143 dans la direction du polyester. Les deux carrés additionnés donnent 0,02387. Pour rejoindre F depuis B, les écarts valent environ 0,941 et 0,786. Leur somme de carrés vaut environ 1,503. Les écarts au carré donnent plus de poids à un écart important et empêchent un écart négatif sur une colonne d'effacer un écart positif sur l'autre.

Le premier centre du groupe ABC est déplacé à la moyenne des trois points. On ajoute les trois abscisses et on divise par 3, puis on refait séparément le calcul pour les trois ordonnées. On ne moyenne jamais l'abscisse avec l'ordonnée. Pour expliquer le groupe à un responsable matière, revenir aux unités d'origine donne 44,67 L/kg et 14 kg/100 kg. Le centre est une moyenne ; aucun lot n'est tenu d'avoir ces deux valeurs à la fois.

### Réaliser les deux colonnes et un tour en Python

La version suivante traduit les deux boucles en opérations séparées. Elle s'applique à des listes non vides de couples numériques complets. Les centres, comme les points, sont exprimés dans l'espace normalisé. Les indices internes 0 et 1 correspondent aux groupes affichés 1 et 2.

```python
points = [(42, 12), (44, 16), (48, 14),
          (68, 36), (72, 40), (76, 38)]

def normaliser_deux(points):
    eaux = [p[0] for p in points]
    matières = [p[1] for p in points]
    xs = normaliser_colonne(eaux)
    ys = normaliser_colonne(matières)
    return list(zip(xs, ys))

def un_tour(points, centres):
    groupes = []
    for point in points:
        d0 = distance_carree(point, centres[0])
        d1 = distance_carree(point, centres[1])
        groupes.append(0 if d0 <= d1 else 1)

    nouveaux = []
    for numero in (0, 1):
        membres = [p for p, g in zip(points, groupes) if g == numero]
        if membres:
            x = sum(p[0] for p in membres) / len(membres)
            y = sum(p[1] for p in membres) / len(membres)
            nouveaux.append((x, y))
        else:
            nouveaux.append(centres[numero])

    dispersion = sum(distance_carree(p, nouveaux[g])
                     for p, g in zip(points, groupes))
    return groupes, nouveaux, dispersion
```

Pour finir l'algorithme, on appelle ce même tour tant qu'une attribution continue de changer. La mémoire `precedent` reçoit la liste de groupes obtenue au tour achevé ; `None` au départ indique qu'aucun résultat précédent n'est encore disponible. Aucune graine aléatoire n'est nécessaire puisque l'on indique les lots initiaux.

```python
def suivre(points, i, j):
    if i == j or not (0 <= i < len(points) and 0 <= j < len(points)):
        raise ValueError("Il faut deux lots distincts du tableau.")
    centres = [points[i], points[j]]
    precedent = None
    historique = []
    while True:
        groupes, centres, perte = un_tour(points, centres)
        historique.append((groupes, centres, perte))
        if groupes == precedent:
            return historique
        precedent = groupes

reduits = normaliser_deux(points)
tours = suivre(reduits, 0, 5)
assert tours[-1][0] == [0, 0, 0, 1, 1, 1]
assert round(tours[-1][2], 5) == 0.06424
assert len(suivre(reduits, 0, 1)) == 3
assert normaliser_colonne([7, 7, 7]) == [0.0, 0.0, 0.0]
```

Pour vérifier le cas d'égalité, placez le point (0,5 ; 0) exactement entre les centres (0 ; 0) et (1 ; 0). Les carrés des distances valent tous deux 0,25. La convention donne le premier groupe. Pour tester un groupe vide, donnez à tous les lots exactement les mêmes coordonnées : le départ peut utiliser deux indices distincts mais ces deux centres ont alors la même position. Chaque lot va au premier groupe. Conserver le second centre permet au programme d'arriver au test d'arrêt sans diviser par zéro.

### Calculer le travail et préparer un transfert

Pour deux centres et six lots, un tour compare 6 × 2 = 12 distances d'affectation. Pour 600 lots, le même tour en calcule 1 200. La mise à jour des moyennes et le calcul de la dispersion demandent en plus de parcourir les groupes. Si l'on passe de deux mesures à dix mesures par lot, chaque distance demande dix écarts au carré. Ces comptes séparent le nombre d'objets, le nombre de centres et le nombre de mesures.

Dans un laboratoire de matériaux, on peut remplacer les deux colonnes par la densité et l'allongement à la rupture. Un relevé sans unité doit être renseigné avant le calcul ; une mesure manquante n'est pas zéro. Une nouvelle série dont l'allongement dépasse tous les maxima observés peut avoir une coordonnée supérieure à 1 si on réutilise les bornes de la série initiale. Il faut alors décider si l'on décrit une nouvelle population ou si l'on applique une échelle déjà fixée. Pour comparer une nouvelle série aux anciens groupes, conserver les bornes et les centres d'origine permet de garder le même repère.

### Solution du défi · Design de matériaux · classer quatre mailles candidates

Les intervalles ont pour largeurs 70 g/m² et 40 points de pourcentage. K1 et K4 deviennent (0 ; 0) et (1 ; 1). K2 devient (10/70 ; 5/40), soit environ (0,143 ; 0,125). Sa distance carrée à K1 vaut environ 0,036 ; celle à K4 environ 1,500. K2 rejoint donc K1. Par symétrie K3 rejoint K4. Les centres des paires valent (165 g/m² ; 22,5 %) et (225 g/m² ; 57,5 %). Le tour suivant conserve les groupes. Pour une manche, l'allongement en charge ne suffit pas à caractériser le maintien. On peut comparer la récupération élastique après retrait de la charge, mesurée après le même délai et le même nombre de cycles sur chaque maille. Cette propriété supplémentaire pourrait modifier le choix de prototypes à essayer.
