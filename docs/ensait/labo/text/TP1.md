# TP1 · Retrouver un article dans le nuancier

**Travail individuel · 180 min.** Un styliste demande le satin qui porte la référence 147. Le catalogue est trié par numéro. Vous devez dire si la référence existe, rendre le nom de l’article et expliquer combien de fiches vous avez consultées. Matériel : `data/references.csv`, le carnet étudiant TP1 et l’onglet « Nuancier » du laboratoire.

## Avant de programmer · 25 min

Une référence est un identifiant. Deux tissus de teintes proches peuvent avoir des références éloignées. Les huit fiches, dans l’ordre du fichier, sont les suivantes.

| Référence | 104 | 108 | 115 | 126 | 133 | 147 | 152 | 168 |
|---|---|---|---|---|---|---|---|---|
| Article | Voile écru | Popeline sauge | Jersey corail | Twill ardoise | Molleton sable | Satin prune | Denim indigo | Lin naturel |

1. Sur papier, numérotez les positions de 0 à 7. Repérez la position de 147. Quelle réponse donneriez-vous pour 146 ?
2. Écrivez le contrat de votre fonction. Identifiez l’entrée, les deux sorties et le sens d’une sortie vide. Distinguez la position d’une fiche et la référence écrite dessus.
3. Fixez la règle de mesure. Chaque lecture d’une fiche compte pour une consultation, même si plusieurs comparaisons utilisent ensuite la valeur lue.

## Parcourir le catalogue · 40 min

Écrivez `recherche_lineaire(references, cible)`. Commencez avec une trace vide. Lisez les références de gauche à droite. Ajoutez la référence lue à la trace. Arrêtez dès que la référence est égale à la cible. Si la liste finit avant de la trouver, rendez `None` et la trace. Utilisez `enumerate` pour lire ensemble la position et la valeur. Faites une première exécution avec 147, puis une avec 146. Consultez le nom de l’article dans la seconde colonne uniquement si la réponse contient une position.

## Réduire la zone de recherche · 45 min

Écrivez `recherche_dichotomique(references, cible)`. Appelez « gauche » et « droite » les deux positions encore possibles aux extrémités, bornes incluses. Tant que gauche est inférieur ou égal à droite, lisez la fiche du milieu. En Python, `(gauche + droite) // 2` donne un milieu entier, arrondi vers le bas. Si la valeur est trop petite, quelle position devient la première candidate ? Que faire si elle est trop grande ? Pourquoi la boucle finit-elle, même lorsque la cible est absente ? Complétez cette trace avant de lancer le programme.

| Cible | Gauche au départ | Droite au départ | Première référence consultée | Suite à calculer |
|---|---|---|---|---|
| 147 | 0 | 7 | 126 | Positions restantes et résultat |
| 146 | 0 | 7 | 126 | Positions restantes et résultat |

## Tester et mesurer · 45 min

Créez cinq tests vérifiant la position rendue par les deux fonctions : liste vide, premier article, dernier article, référence absente entre deux fiches, liste à une fiche contenant la cible. Dans le laboratoire, essayez 104, 147, 168 et 146. Notez le nombre de consultations de chaque méthode. Faites une prédiction pour 999 avant d’afficher la trace. Que pouvez-vous dire d’un catalogue de 1 024 références ? Comptez des fiches, pas des secondes.

## Expérience facultative · Chronométrer la recherche

Sur des catalogues triés de 32, 128 puis 1 024 références paires, cherchez une référence impaire supérieure à la plus grande fiche. Prévoyez le nombre de lectures de chaque méthode. Dans le carnet, exécutez la cellule « Expérience facultative », ou lancez `python python/tp1_chrono.py` depuis le laboratoire. Le programme construit chaque catalogue avant la mesure. Pour chaque méthode, il chronomètre cinq séries de 200 appels sur le même catalogue. Relevez les temps en microsecondes par appel. La méthode qui lit le moins de fiches est-elle toujours la plus rapide dans vos mesures ?

## Restituer · 25 min

Remettez votre carnet exécuté, votre tableau de traces pour 147 et 146 et vos cinq tests. Expliquez en trois phrases pourquoi le tri est indispensable à la seconde méthode. Proposez un contrôle simple à faire lorsque le magasin importe un nouveau catalogue. Indiquez une limite de la mesure choisie.

## Corrigé · Contrat et parcours

L’entrée est une liste de références entières et une cible. Une recherche rend la position ou `None`, puis la liste ordonnée des fiches réellement consultées. Une trace vide signifie qu’aucune fiche n’a été lue. La position 0 est valide, d’où le test `indice is not None`. Le 147 est à la position 5, qui désigne la sixième fiche, « Satin prune ». La référence 146 est absente.

```python
def recherche_lineaire(references, cible):
    trace = []
    for indice, reference in enumerate(references):
        trace.append(reference)
        if reference == cible:
            return indice, trace
    return None, trace
```

Le retour d’échec vient après la boucle. S’il était placé dans la boucle après le premier essai, toute cible autre que 104 serait déclarée absente.

## Corrigé · Découpage et mesures

Pour 147, le milieu de [0, 7] est 3 et porte 126. On garde [4, 7] ; le milieu 5 porte 147. Pour 146, on garde d’abord [4, 7], puis [4, 4], car 147 est trop grand. La fiche 4 porte 133. Les nouvelles bornes [5, 4] ne laissent aucune fiche. À chaque échec le milieu sort de la zone. Il reste strictement moins de fiches.

```python
def recherche_dichotomique(references, cible):
    gauche, droite = 0, len(references) - 1
    trace = []
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        valeur = references[milieu]
        trace.append(valeur)
        if valeur == cible:
            return milieu, trace
        if valeur < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return None, trace
```

| Cible | Position | Lectures linéaires | Trace dichotomique | Nombre |
|---|---|---|---|---|
| 104 | 0 | 1 | 126 → 108 → 104 | 3 |
| 147 | 5 | 6 | 126 → 147 | 2 |
| 168 | 7 | 8 | 126 → 147 → 152 → 168 | 4 |
| 146 | absente | 8 | 126 → 147 → 133 | 3 |
| 999 | absente | 8 | 126 → 147 → 152 → 168 | 4 |

La recherche linéaire lit au plus 1 024 fiches sur 1 024, contre 11 pour cette recherche dichotomique. Le premier article favorise ici le parcours linéaire. Sur une liste triée, une comparaison exclut toutes les valeurs situées du mauvais côté du milieu. Si des fiches changent de place, une référence présente peut alors être écartée. À l’import, on peut vérifier `references == sorted(set(references))` pour ce catalogue aux identifiants uniques. Le coût de ce contrôle et la lecture du fichier s’ajoutent au temps réel.

## Corrigé · Tests reproductibles

```python
for chercher in [recherche_lineaire, recherche_dichotomique]:
    assert chercher([], 147) == (None, [])
    assert chercher([104, 147, 168], 104)[0] == 0
    assert chercher([104, 147, 168], 168)[0] == 2
    assert chercher([104, 147, 168], 146)[0] is None
    assert chercher([147], 147) == (0, [147])
```

Une assertion compare le résultat du programme avec une valeur attendue établie avant l’exécution. Le compteur `len(trace)` mesure le nombre de consultations. Enregistrer toute la trace occupe de la mémoire. En exploitation, un simple compteur suffit si l’on souhaite seulement le nombre.


## Corrigé · Interpréter le chronométrage facultatif

La cible est plus grande que toute référence du catalogue. Le parcours linéaire lit donc 32, 128 et 1 024 fiches. Avec le milieu entier arrondi vers le bas et les bornes incluses, la dichotomie en lit respectivement 6, 8 et 11. Le script prend la médiane des cinq durées, divise par 200 pour obtenir des secondes par appel, puis multiplie par un million pour obtenir des microsecondes. Le chronomètre inclut les comparaisons, les boucles et la construction de la trace. La création du catalogue et l’affichage sont effectués hors mesure. Les durées dépendent de la machine, de la version de Python et de la charge en cours. Un nombre de lectures fixé ne détermine pas une durée universelle.

### Quand le coût de préparation devient-il intéressant ?

Une boutique change son catalogue chaque matin. Sur un modèle de coût pédagogique, préparer un index demande 9 000 opérations, lire une référence sans index en demande 500 en moyenne et chercher dans l’index en demande 10. Les trois nombres sont exprimés dans **la même unité de travail**. Ils illustrent un calcul de seuil et ne sont pas des durées observées sur nos huit articles.

Avec 15 demandes, le parcours coûte 15 × 500 = 7 500 opérations. Le choix indexé coûte 9 000 + 15 × 10 = 9 150. Avec 30 demandes, le parcours coûte 15 000 opérations et le choix indexé 9 300. Chaque demande fait économiser 490 opérations une fois la préparation payée. Il faut donc plus de 9 000 / 490, soit **au moins 19 demandes**, pour que l’index coûte moins cher dans ce modèle. À 18 demandes, les coûts sont 9 000 contre 9 180. À 19, ils sont 9 500 contre 9 190.

Si le catalogue reste utilisable plusieurs jours, additionner les demandes sur toute sa période de validité. S’il change après chaque coupe, le travail de mise à jour doit également être mesuré. Avant de recommander l’index à l’atelier, demander combien de recherches et de modifications il effectue réellement.
